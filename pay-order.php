<?php
// Claude Institute: create a Razorpay order for the "Pay now" box.
// The key secret is read from private/razorpay.php on the server (never stored in Git).
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

function fail(string $msg, int $code = 422): void { http_response_code($code); echo json_encode(['ok' => false, 'error' => $msg]); exit; }
function clean(string $v, int $max): string { return mb_substr(trim(preg_replace('/[\x00-\x1F\x7F]+/u', ' ', $v) ?? ''), 0, $max); }

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') fail('Method not allowed', 405);
$cfgFile = __DIR__ . '/private/razorpay.php';
if (!is_file($cfgFile)) fail('Online payment is not set up yet. Please call +91 78678 48484.', 503);
$cfg = require $cfgFile;
if (empty($cfg['key_id']) || empty($cfg['key_secret'])) fail('Online payment is not set up yet. Please call +91 78678 48484.', 503);

if (!empty($_POST['website'])) fail('Please try again.');           // honeypot
$name    = clean((string)($_POST['name'] ?? ''), 80);
$phone   = preg_replace('/[\s\-()]/', '', (string)($_POST['phone'] ?? '')) ?? '';
$email   = clean((string)($_POST['email'] ?? ''), 120);
$purpose = (string)($_POST['purpose'] ?? '');
$amount  = (int) round((float) str_replace(',', '', (string)($_POST['amount'] ?? '0')));
$consent = ($_POST['consent'] ?? '') === 'yes';
$purposes = ['Registration fee', 'Course fee', 'EMI / instalment', 'Other'];

if (mb_strlen($name) < 2)                          fail('Please enter your full name.');
if (!preg_match('/^(\+?91)?[6-9]\d{9}$/', $phone)) fail('Please enter a valid 10-digit Indian mobile number.');
if (!filter_var($email, FILTER_VALIDATE_EMAIL))    fail('Please enter a valid email address.');
if (!in_array($purpose, $purposes, true))          fail('Please choose what the payment is for.');
if ($amount < 1 || $amount > 500000)               fail('Please enter an amount between ₹1 and ₹5,00,000.');
if (!$consent)                                     fail('Please accept the terms and refund policy.');

$receipt = 'CI-' . date('ymdHis') . '-' . bin2hex(random_bytes(2));
$payload = json_encode([
    'amount'   => $amount * 100,          // paise
    'currency' => 'INR',
    'receipt'  => $receipt,
    'notes'    => ['name' => $name, 'phone' => $phone, 'email' => $email, 'purpose' => $purpose],
]);
$ch = curl_init('https://api.razorpay.com/v1/orders');
curl_setopt_array($ch, [
    CURLOPT_POST => true, CURLOPT_POSTFIELDS => $payload, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 20,
    CURLOPT_USERPWD => $cfg['key_id'] . ':' . $cfg['key_secret'],
    CURLOPT_HTTPHEADER => ['Content-Type: application/json'],
]);
$res  = curl_exec($ch);
$code = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE);
curl_close($ch);
$order = is_string($res) ? json_decode($res, true) : null;
if ($code !== 200 || empty($order['id'])) {
    error_log('Razorpay order failed: HTTP ' . $code . ' ' . substr((string)$res, 0, 300));
    fail('We could not start the payment. Please try again or call +91 78678 48484.', 502);
}
echo json_encode([
    'ok' => true, 'key' => $cfg['key_id'], 'order_id' => $order['id'], 'amount' => $order['amount'],
    'name' => $name, 'email' => $email, 'phone' => $phone, 'purpose' => $purpose,
]);

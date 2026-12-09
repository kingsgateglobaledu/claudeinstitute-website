<?php
// Claude Institute: verify a Razorpay payment signature, record it, and email the institute and payer.
declare(strict_types=1);
const NOTIFY_TO = 'info@claudeinstitute.in';
const MAIL_FROM = 'info@claudeinstitute.in';

function go(string $to): void { header('Location: ' . $to, true, 303); exit; }
function csv_safe(string $v): string { return preg_match('/^[=+\-@\t\r]/', $v) ? "'" . $v : $v; }

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') go('pay.html');
$cfgFile = __DIR__ . '/private/razorpay.php';
if (!is_file($cfgFile)) go('pay.html?status=error');
$cfg = require $cfgFile;

$orderId   = (string)($_POST['razorpay_order_id'] ?? '');
$paymentId = (string)($_POST['razorpay_payment_id'] ?? '');
$signature = (string)($_POST['razorpay_signature'] ?? '');
if (!preg_match('/^order_[A-Za-z0-9]+$/', $orderId) || !preg_match('/^pay_[A-Za-z0-9]+$/', $paymentId) || !preg_match('/^[a-f0-9]{64}$/', $signature)) go('pay.html?status=error');

$expected = hash_hmac('sha256', $orderId . '|' . $paymentId, (string)$cfg['key_secret']);
if (!hash_equals($expected, $signature)) go('pay.html?status=error');

// Read the order from Razorpay so amounts and details come from Razorpay, not the browser.
$ch = curl_init('https://api.razorpay.com/v1/orders/' . rawurlencode($orderId));
curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 20, CURLOPT_USERPWD => $cfg['key_id'] . ':' . $cfg['key_secret']]);
$order = json_decode((string) curl_exec($ch), true) ?: [];
curl_close($ch);
$notes   = $order['notes'] ?? [];
$amount  = isset($order['amount']) ? number_format(((int)$order['amount']) / 100, 2) : '';
$name    = (string)($notes['name'] ?? ''); $phone = (string)($notes['phone'] ?? '');
$email   = (string)($notes['email'] ?? ''); $purpose = (string)($notes['purpose'] ?? '');
$receipt = (string)($order['receipt'] ?? '');
$when    = (new DateTime('now', new DateTimeZone('Asia/Kolkata')))->format('Y-m-d H:i:s');

// Record outside the public web folder.
$dir = dirname(__DIR__) . '/claude-leads';
if (!is_dir($dir)) @mkdir($dir, 0750, true);
$file = $dir . '/payments.csv';
$new = !is_file($file);
if ($fh = @fopen($file, 'a')) {
    if (flock($fh, LOCK_EX)) {
        if ($new) fputcsv($fh, ['time_ist', 'payment_id', 'order_id', 'receipt', 'amount_inr', 'purpose', 'name', 'phone', 'email']);
        fputcsv($fh, array_map('csv_safe', [$when, $paymentId, $orderId, $receipt, $amount, $purpose, $name, $phone, $email]));
        flock($fh, LOCK_UN);
    }
    fclose($fh);
}

$headers = 'From: Claude Institute <' . MAIL_FROM . ">\r\nContent-Type: text/plain; charset=UTF-8";
$body = "Payment received\n\nAmount: Rs $amount\nPurpose: $purpose\nName: $name\nPhone: $phone\nEmail: $email\nPayment ID: $paymentId\nOrder ID: $orderId\nReceipt: $receipt\nTime: $when IST\n";
@mail(NOTIFY_TO, 'Payment received: Rs ' . $amount . ' - ' . $name, $body, $headers . "\r\nReply-To: " . $email);
if (filter_var($email, FILTER_VALIDATE_EMAIL)) {
    $msg = "Dear $name,\n\nThank you. We have received your payment to Claude Institute.\n\nAmount: Rs $amount\nFor: $purpose\nPayment ID: $paymentId\nDate: $when IST\n\nKeep this email for your records. For any questions, call +91 78678 48484 or reply to this email.\n\nClaude Institute\nwww.claudeinstitute.in\n";
    @mail($email, 'Payment received - Claude Institute', $msg, $headers . "\r\nReply-To: " . NOTIFY_TO);
}
go('payment-success.html?ref=' . rawurlencode($paymentId));

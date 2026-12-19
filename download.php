<?php
// Claude Institute: gated brochure download.
// Works only with a signed link from brochure.php (after the lead form)
// or with the WhatsApp key. Everyone else is sent to the enquiry form.
declare(strict_types=1);

$cfg = require __DIR__ . '/private/brochure-config.php';

$ok = false;

// 1) Signed link from the website lead form: t = expiry.signature
$t = (string) ($_GET['t'] ?? '');
if (preg_match('/^(\d{10})\.([a-f0-9]{64})$/', $t, $m)) {
    $exp = (int) $m[1];
    $sig = hash_hmac('sha256', 'brochure|' . $exp, $cfg['secret']);
    if ($exp >= time() && hash_equals($sig, $m[2])) { $ok = true; }
}

// 2) WhatsApp key (these leads already filled the Meta lead form)
$key = (string) ($_GET['key'] ?? '');
if (!$ok && $key !== '' && hash_equals($cfg['wati_key'], $key)) { $ok = true; }

if (!$ok) {
    header('Cache-Control: no-store');
    header('Location: digital-marketing-course.html#lead-hero', true, 303);
    exit;
}

// Newest brochure first; fall back to the older one until it is uploaded.
$candidates = [
    __DIR__ . '/private/claude-institute-brochure.pdf',
    __DIR__ . '/brochures/claude-institute-digital-marketing-brochure.pdf',
];
$file = null;
foreach ($candidates as $c) { if (is_file($c) && is_readable($c)) { $file = $c; break; } }

if ($file === null) {
    http_response_code(404);
    header('Content-Type: text/plain; charset=utf-8');
    echo 'The brochure is being updated. Please call or WhatsApp +91 78678 48484.';
    exit;
}

header('Content-Type: application/pdf');
header('Content-Disposition: attachment; filename="Claude-Institute-Digital-Marketing-Brochure.pdf"');
header('Content-Length: ' . filesize($file));
header('Cache-Control: private, no-store');
header('X-Robots-Tag: noindex');
readfile($file);
exit;

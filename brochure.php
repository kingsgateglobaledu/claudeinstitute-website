<?php
// Claude Institute: brochure / syllabus download lead capture.
// Saves the enquiry outside the public web folder, emails it to the institute,
// then sends the visitor to the thank-you page with the download link.
declare(strict_types=1);

const NOTIFY_TO   = 'info@claudeinstitute.in';
const MAIL_FROM   = 'info@claudeinstitute.in';
const MIN_SECONDS = 3;  // forms submitted faster than this are treated as bots

$courses = [
    'dm'  => 'Digital Marketing with Gen AI (3 months)',
];
$modes = ['Live online', 'Delhi NCR centre', 'Not sure yet'];

function back_with_error(string $msg): void {
    http_response_code(422);
    header('Content-Type: text/html; charset=utf-8');
    $safe = htmlspecialchars($msg, ENT_QUOTES, 'UTF-8');
    echo '<!DOCTYPE html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
       . '<meta name="robots" content="noindex"><title>Please check your details | Claude Institute</title>'
       . '<link rel="stylesheet" href="css/site.css"></head><body><main class="wrap" style="padding:60px 22px">'
       . '<h1>Please check your details</h1><p class="lead">' . $safe . '</p>'
       . '<p><a class="btn" href="javascript:history.back()">Go back</a></p></main></body></html>';
    exit;
}

function clean(string $v, int $max): string {
    $v = trim(preg_replace('/[\x00-\x1F\x7F]+/u', ' ', $v) ?? '');
    return mb_substr($v, 0, $max);
}

// Stop spreadsheet formula injection when the CSV is opened in Excel.
function csv_safe(string $v): string {
    return preg_match('/^[=+\-@\t\r]/', $v) ? "'" . $v : $v;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Location: digital-marketing-course.html', true, 303);
    exit;
}

// Bot checks: honeypot must be empty, form must not be submitted instantly.
if (!empty($_POST['website'])) { header('Location: thank-you.html', true, 303); exit; }
$ts = (int) ($_POST['ts'] ?? 0);
if ($ts > 0 && (microtime(true) * 1000 - $ts) < MIN_SECONDS * 1000) { header('Location: thank-you.html', true, 303); exit; }

$name   = clean((string) ($_POST['name'] ?? ''), 80);
$phone  = preg_replace('/[\s\-()]/', '', (string) ($_POST['phone'] ?? '')) ?? '';
$email  = clean((string) ($_POST['email'] ?? ''), 120);
$city   = clean((string) ($_POST['city'] ?? ''), 60);
$course = (string) ($_POST['course'] ?? 'dm');
$mode   = (string) ($_POST['mode'] ?? 'Not sure yet');
$kind   = in_array($_POST['kind'] ?? '', ['syllabus', 'counselling'], true) ? $_POST['kind'] : 'brochure';
$consent = ($_POST['consent'] ?? '') === 'yes';
// Lead source (filled by js/site.js from UTM tags, ad click IDs or the referrer)
$src = [];
foreach (['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'fbclid', 'landing_page', 'first_touch'] as $k) {
    $src[$k] = clean((string) ($_POST[$k] ?? ''), 150);
}
if ($src['utm_source'] === '') { $src['utm_source'] = '(not set)'; }

if (mb_strlen($name) < 2)                                  back_with_error('Please enter your name.');
if (!preg_match('/^(\+?91)?[6-9]\d{9}$/', $phone))         back_with_error('Please enter a valid 10-digit Indian mobile number.');
if (!filter_var($email, FILTER_VALIDATE_EMAIL))            back_with_error('Please enter a valid email address.');
if (mb_strlen($city) < 2)                                  back_with_error('Please enter your city.');
if (!isset($courses[$course]))                             $course = 'dm';
if (!in_array($mode, $modes, true))                        $mode = 'Not sure yet';
if (!$consent)                                             back_with_error('Please tick the box to agree to be contacted.');

$when = (new DateTime('now', new DateTimeZone('Asia/Kolkata')))->format('Y-m-d H:i:s');
$ip   = $_SERVER['REMOTE_ADDR'] ?? '';

// 1) Save to a CSV outside public_html (not reachable from the web).
$dir = dirname(__DIR__) . '/claude-leads';
if (!is_dir($dir)) { @mkdir($dir, 0750, true); }
if (is_dir($dir) && is_writable($dir)) {
    $file = $dir . '/leads.csv';
    $cols = ['date_time', 'name', 'phone', 'email', 'city', 'course', 'mode', 'download', 'ip',
             'utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'gclid', 'fbclid', 'landing_page', 'first_touch'];
    // Older leads.csv files have no source columns: keep them as a dated copy and start a new file.
    if (file_exists($file) && ($h = @fopen($file, 'rb'))) {
        $head = (string) fgets($h); fclose($h);
        if (strpos($head, 'utm_source') === false) { @rename($file, $dir . '/leads-before-utm-' . date('Ymd-His') . '.csv'); }
    }
    $new  = !file_exists($file);
    if ($fh = @fopen($file, 'ab')) {
        if (flock($fh, LOCK_EX)) {
            if ($new) fputcsv($fh, $cols, ',', '"', '\\');
            fputcsv($fh, array_map('csv_safe', array_merge([$when, $name, $phone, $email, $city, $courses[$course], $mode, $kind, $ip], array_values($src))), ',', '"', '\\');
            flock($fh, LOCK_UN);
        }
        fclose($fh);
    }
}

// 2) Email the enquiry to the institute.
$subject = ($kind === 'counselling' ? 'New free counselling request: ' : 'New ' . $kind . ' download: ') . $courses[$course] . ' - ' . $name;
$body = "New enquiry from claudeinstitute.in\n\n"
      . "Name:    $name\nPhone:   $phone\nEmail:   $email\nCity:    $city\n"
      . "Course:  {$courses[$course]}\nMode:    $mode\nRequest: $kind\nTime:    $when IST\n\n"
      . "--- Lead source ---\n"
      . "Source / medium: {$src['utm_source']} / {$src['utm_medium']}\n"
      . "Campaign: {$src['utm_campaign']}\nAd / content: {$src['utm_content']}\nKeyword: {$src['utm_term']}\n"
      . "Landing page: {$src['landing_page']}\nFirst visit from: {$src['first_touch']}\n"
      . ($src['gclid'] !== '' ? "Google Ads click ID: {$src['gclid']}\n" : '')
      . ($src['fbclid'] !== '' ? "Meta click ID: {$src['fbclid']}\n" : '');
$headers = [
    'From: Claude Institute Website <' . MAIL_FROM . '>',
    'Reply-To: ' . $email,           // validated by FILTER_VALIDATE_EMAIL, so no header injection
    'Content-Type: text/plain; charset=UTF-8',
];
@mail(NOTIFY_TO, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, implode("\r\n", $headers), '-f' . MAIL_FROM);

// 3) Send the visitor to the thank-you page with a signed brochure link (valid 24 hours).
//    download.php checks the signature with the same secret in private/brochure-config.php.
$tok = '';
$cfgFile = __DIR__ . '/private/brochure-config.php';
if (is_file($cfgFile)) {
    $cfg = require $cfgFile;
    if (is_array($cfg) && !empty($cfg['secret'])) {
        $exp = time() + 86400;
        $tok = $exp . '.' . hash_hmac('sha256', 'brochure|' . $exp, (string) $cfg['secret']);
    }
}
header('Location: thank-you.html?c=' . $course . '&k=' . $kind . ($tok !== '' ? '&t=' . $tok : ''), true, 303);
exit;

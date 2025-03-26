<?php
highlight_file(__FILE__);

if (isset($_GET['ip'])) {
    $ip = $_GET['ip'];
    if (preg_match('/ /', $ip)) {
        die('不能有空格');
    }
    if (preg_match('/flag/', $ip)) {
        die('不能有flag');
    }
    if (preg_match('/\\\\|`|\'|\"/', $ip)) { # 不能有\ ` ' "
        die('不能有特殊字符');
    }
    $output = shell_exec('ping -c 3 ' . $ip);
    echo "<pre>" . $output . "</pre>";
} else {
    die('?ip=');
}
?>

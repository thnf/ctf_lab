<?php
highlight_file(__FILE__);

// 判断字符串str是否以start开头
function startsWith($str, $start)
{
    $len = strlen($start);
    return (substr($str, 0, $len) === $start);
}

if (isset($_GET['file'])) {
    $file = $_GET['file'];
    if (startsWith($file, 'files/')) {
        include $file;
    } else {
        die('路径必须以"files/"开头');
    }
} else {
    die('可以试试这个: ?file=files/test.txt');
}
?>

<?php

// 判断字符串str是否以start开头
function startsWith($str, $start)
{
    $len = strlen($start);
    return (substr($str, 0, $len) === $start);
}

if (isset($_GET['file'])) {
    $file = $_GET['file'];
    if (startsWith($file, 'phar://')) {
        include $file;
    } else {
        echo '你会用phar://吗？';
    }
} else {
    echo '试试文件包含吧！';
}

// upload.html可以上传文件哦!
echo '<br>';
highlight_file(__FILE__);
?>

<?php
highlight_file(__FILE__);

if ($_GET['id'] === '666') {
    system('cat /flag'); // 执行cat命令显示文件/flag的内容
} else {
    echo '你会传GET请求的参数吗';
}
?>

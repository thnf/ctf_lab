<?php
highlight_file(__FILE__);

if ($_GET['username'] === 'admin' && $_GET['passwd'] === '734&+*aTODO') {
    system('cat /flag'); // 执行cat命令显示文件/flag的内容
} else {
    echo '这个GET参数有点奇怪!';
}
?>

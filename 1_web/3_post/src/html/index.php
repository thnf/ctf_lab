<?php
highlight_file(__FILE__);

if ($_POST['username'] === 'balabala' && $_POST['passwd'] === '734&+*aTODO') {
    system('cat /flag'); // 执行cat命令显示文件/flag的内容
} else {
    echo 'POST请求的参数你会传吗';
}
?>

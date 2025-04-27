<?php

class Flag {
    public $password = 2;
    public function __destruct() {
        if ($this->password === 1) {
            system('cat /flag');
        }
    }
}

// 不能以phar://开头
function isPhar($path) {
    if (stripos($path, 'phar://') === 0) {
        return true;
    }
    return false;
}

if (isset($_GET['file'])) {
    $filePath = $_GET['file'];
    if (isPhar($filePath)) {
        echo '不能以phar://开头';
    } else {
        echo sha1_file($filePath);
    }
} else {
    echo '请提供文件路径';
}
echo '<br><a href="/">回到首页</a>';
?>

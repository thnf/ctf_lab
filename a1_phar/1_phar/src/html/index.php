<?php
class Flag {
    public $password = 2;
    public function __destruct() {
        if ($this->password === 1) {
            system('cat /flag');
        }
    }
}
if (file_exists('phar://upload/filename/test.txt')) {
    echo '找到了!<br>';
} else {
    echo '没有这个文件<br>';
}
echo '<a href="upload.html">点击这里上传文件</a><br>';
highlight_file(__FILE__);
?>

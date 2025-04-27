<?php
class Flag {
    public $num = 2;
    public function __destruct() {
        if ($this->num === 1) {
            system('cat /flag');
        }
    }
}
if (file_exists('phar://a.phar/filename.txt')) {
    echo 'file exists<br>';
} else {
    echo 'file not exists<br>';
}
highlight_file(__FILE__);
?>

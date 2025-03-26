<?php
highlight_file(__FILE__);

if (isset($_GET['file'])) {
    $file = $_GET['file'];
    include $file;
} else {
    die('可以试试这个: ?file=flag.php');
}
?>

<?php
highlight_file(__FILE__);

if (isset($_GET['file'])) {
    include $_GET['file'];
} else {
    die('?file=');
}
?>

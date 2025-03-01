<?php

// 提示代码（其他代码未指出）：

if (preg_match('/union/', $id)) {
    die('no union');
}
$id = preg_replace('/select/i', '', $id);

?>

<?php

// 提示代码（其他代码未指出）：
if (preg_match('/union/i', $id)) {
    die('no union');
}
if (preg_match('/and/i', $id)) {
    die('no and');
}
$id = preg_replace('/\/\*/', '', $id); // 过滤/*
$id = preg_replace('/--/', '', $id); // 过滤--
$id = preg_replace('/#/', '', $id); // 过滤#
$id = preg_replace('/ /', '', $id); // 过滤空格

?>

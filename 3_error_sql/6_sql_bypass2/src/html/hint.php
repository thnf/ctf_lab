<?php

// 提示代码（其他代码未指出）：

$id = preg_replace('/\/\*/', '', $id); // 过滤/*
$id = preg_replace('/--/', '', $id); // 过滤--
$id = preg_replace('/#/', '', $id); // 过滤#
$id = preg_replace('/ /', '', $id); // 过滤空格

?>

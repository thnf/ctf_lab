<?php

echo "<p>欢迎来到我的日志</p>";
echo "<p><a href=/?file=file1.txt>2025.05.01</a></p>";
echo "<p><a href=/?file=file2.txt>2025.05.02</a></p>";
echo "<p>";

if (isset($_GET['file'])) {
  $file = $_GET['file'];
  $filepath = './files/' . $file;

  assert("strpos('$file', '..') === false") or die("非法文件！");

  if (file_exists($filepath)) {
    include($filepath);
  } else {
    echo '文件找不到';
  }
}

echo "</p>";

highlight_file(__FILE__);
?>
<?php
  $filename = urldecode($_GET["file"]);
  if (strpos($filename, "/") !== false || strpos($filename, ".") !== false) {
    $contentType = mime_content_type("hack.png");
    header("Content-type: $contentType");
    readfile("hack.png");
  } else {
    $filePath = "images/" . urldecode($filename);
    $contentType = mime_content_type($filePath);
    header("Content-type: $contentType");
    readfile($filePath);
  }
?>

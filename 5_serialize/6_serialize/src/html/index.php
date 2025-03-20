<?php
highlight_file(__FILE__);

class Person {
    private $name;
    private $age;

    function __construct($name, $age) {
        $this->name = $name;
        $this->age = $age;
    }

    function __destruct() {
        $func = $this->name;
        $func($this->age);
    }

    function __wakeup() {
        $this->age = 18;
    }
}

$person = unserialize($_POST['person']);
if ($person === false) {
    die('please post data!');
}
?>

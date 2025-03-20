<?php
highlight_file(__FILE__);

class Person {
    private $name;
    private $age;

    function __destruct() {
        $this->age = uniqid();
        if ($this->name === $this->age) {
            system('cat /flag');
        } else {
            echo 'no flag';
        }
    }
}

$person = unserialize($_POST['person']);
if ($person === false) {
    die('please post data!');
}
?>

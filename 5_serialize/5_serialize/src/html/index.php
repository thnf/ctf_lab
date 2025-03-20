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
        if ($this->age === 19) {
            $func = $this->name;
            $func($this->age);
        }
    }

    function __toString() {
        return file_get_contents($this->name);
    }

    function __wakeup() {
        $this->age = 18;
    }


    function getName() {
        return $this->name;
    }

    function getAge() {
        return $this->age;
    }
}

$person = unserialize($_POST['person']);
if ($person === false) {
    die('please post data!');
}
echo $person;
?>

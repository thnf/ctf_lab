<?php
highlight_file(__FILE__);

class Person {
    protected $name;
    private $age;

    function __construct($name, $age) {
        $this->name = $name;
        $this->age = $age;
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
if ($person->getName() === 'admin333' && $person->getAge() === 18) {
    system('cat /flag');
} else {
    echo 'wrong!';
}
?>

<?php
highlight_file(__FILE__);

class Person {
    public $name;
    public $age;

    function __construct($name, $age) {
        $this->name = $name;
        $this->age = $age;
    }
}

$person = unserialize($_POST['person']);
if ($person->name === 'admin333' && $person->age === 18) {
    system('cat /flag');
} else {
    echo 'wrong!';
}
?>

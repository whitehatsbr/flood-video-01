<?php
if ($_POST['login']=='test') {
    if ($_POST['password']=='123') {
        echo 'Success';
    } else {
        echo 'Login or password incorrect';
    }
} else {
    echo 'Login or password incorrect';
}
<!-- php -S 0.0.0.0:8080 -->

<?php
header('Content-Type: application/json');

$user = ['id' => 1, 'name' => 'Chevy Chase'];
echo json_encode($user);

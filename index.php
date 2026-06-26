<!DOCTYPE htm>
<html>
    <body>
        <?php
            echo "Mi nombre es <strong>Jorge</strong>";
            echo "Primer texto" , "segundo texto";
           
            $edad=15;

            $nombre='Alejandro';

            $n1=17;
            $n2=-175;

            $n1=234.12;
            $n2=-12.3e-4; //eso es 12.3.10-4,es decir  0.00123
            
            $nombre='Aleejandro Moreno';
            
            $verdadero=TRUE;
            echo $verdadero;//escribe1
            
            $x=15.5;
            $y=2;
           echo $x+$y,"<br />";//escribe 17.5
           echo $x-$y,"<br />";//escribe 13.5
           echo $x*$y,"<br />";//escribe 31
           echo $x/$y,"<br />";//escribe 7.75
           echo $x%$y,"<br />";//escribe 1, solo coge la parte entera
           
           $x="Hola ";
           $y="a todo el mundo ";
           $z=$x.$y;//$z vale "Hola a todo el mundo"
           
           if($nota>=6){
              echo "Aprobado";
           }
           else { 
                echo "Reprobado";
           }
          
           srand(time()); 
           $diaSemana=rand(1,7); 
           switch ($diaSemana) { 
            case 1: 
               $dia= "Lunes"; 
            break; 
            case 2: 
              $dia= "Martes"; 
            break; 
            case 3: 
               $dia= "Miércoles"; 
            break; 
            case 4: 
               $dia= "Jueves"; 
            case 5: 
              $dia= "Viernes"; 
            break; 
            case 6: 
              $dia= "Sábado"; 
            break; 
            case 7: 
              $dia= "Domingo"; 
            break; 
            default: 
               $dia= "?"; 
           }
           
           $i=1; 
           while ($i<=100){ 
              echo $i . "<br />"; 
              $i++; 
            } 
           
            for($i=1;$i<=1000;$i++){ 
               echo $i . "<br />"; 
            } 
        ?>
    </body>
</html>
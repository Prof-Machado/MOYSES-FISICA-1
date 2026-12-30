(* Problema 11.16 - O Disco Que Gruda No Haltere *)

(* Dados *)
m  = 1.0;
l  = 0.3;
v0 = 3.0;

(* Calculo *)
(* Velocidade do CM apos a colisao (massa total 3m) *)
V = v0/3;

(* Momento angular em relacao ao CM (braco de alavanca l/3) *)
L = m v0 l/3;

(* Momento de inercia do sistema (disco 1 a 2l/3; discos 2+3 a l/3) *)
I = m (2 l/3)^2 + 2 m (l/3)^2;

(* Velocidade angular *)
w = L/I;

(* Resultado *)
Print["V     = ", N[V], " m/s"];
Print["L     = ", N[L], " m (por unidade de m*v0)"];
Print["I     = ", N[I], " m (por unidade de m)"];
Print["omega = ", N[w], " rad/s"];

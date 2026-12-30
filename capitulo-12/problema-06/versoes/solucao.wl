(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.6 *)
(* A Porta Empurrada *)

(* Dados *)
M = 15.0; w = 0.7; m = 1.0; v = 2.5;

(* Momento angular: m v w = I omega, com I da porta em torno da dobradiça *)
I = M w^2/3;
omega = m v w/I;

(* Tempo para girar 90 graus *)
t = (Pi/2)/omega;

(* Resultado *)
Print["I = ", N[I, 3], "; omega = ", N[omega, 5], " rad/s; t = ", N[t, 3], " s"];

(* Problema 11.14 - O Regulador Centrifugo *)

(* Dados *)
m  = 0.2;
r1 = 0.15;
r2 = 0.25;
w1 = 6.0;

(* Calculo *)
(* Momentos de inercia (duas massas m a cada raio, por isso o fator 2) *)
I1 = 2 m r1^2;
I2 = 2 m r2^2;

(* Conservacao do momento angular: I1 w1 = I2 w2 *)
w2 = I1 w1/I2;

(* Energias cineticas e trabalho da forca que afasta as massas *)
K1 = I1 w1^2/2;
K2 = I2 w2^2/2;
W  = K2 - K1;

(* Resultado *)
Print["omega' = ", N[w2], " rad/s"];
Print["K1 = ", N[K1], " J"];
Print["K2 = ", N[K2], " J"];
Print["W  = ", N[W], " J"];

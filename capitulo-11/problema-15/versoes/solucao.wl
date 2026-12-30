(* Problema 11.15 - Impulso Numa Armacao Quadrada *)

(* Dados *)
m  = 1.0;
l  = 1.0;
Pm = 1.0;

(* Calculo *)
r = l/Sqrt[2];              (* distancia do centro ao vertice atingido *)
V = Pm/(4 m);                (* velocidade do CM apos o impulso *)
w = Pm r/(4 m r^2);
wFormula = Pm/(2 Sqrt[2] m l);

(* Resultado *)
Print["V     = ", N[V], " (unidades de l/tempo)"];
Print["omega = ", N[w]];
Print["omega (formula fechada P/(2 Sqrt[2] m l)) = ", N[wFormula]];

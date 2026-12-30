(* Problema 2.2 - Carro de Corrida de 0 a 100 km/h *)

(* Dados *)
v = 100/3.6;
t = 4.0;
g = 9.8;

(* Calculo *)
a = v/t;
d = v*t/2;

(* Resultado *)
Print["a = ", NumberForm[N[a], {3, 2}], " m/s^2 = ", NumberForm[N[a/g], {3, 2}], " g"];
Print["d = ", NumberForm[N[d], {3, 1}], " m"];

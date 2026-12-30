(* Problema 2.8 - O Sinal Amarelo *)

(* Dados *)
d1 = 45.0;
a1 = 3.0;
tAmarelo = 3.0;
a2 = 5.0;
d2 = 30.0;

(* Calculo *)
vmin = (d1 - (1/2)*a1*tAmarelo^2)/tAmarelo;
vmax = Sqrt[2*a2*d2];

(* Resultado *)
Print["v minima = ", NumberForm[N[vmin], {4, 1}], " m/s = ", NumberForm[N[vmin*3.6], {4, 1}], " km/h"];
Print["v maxima = ", NumberForm[N[vmax], {4, 1}], " m/s = ", NumberForm[N[vmax*3.6], {4, 1}], " km/h"];

(* Problema 13.5 - O caixote na carroceria *)

(* Dados *)
v0 = 25.0; A = 2.5; mu = 0.25; g = 9.8;

(* Calculo *)
a = mu g;
tParaCaminhao = v0/A;
tParaCaixote = v0/a;

vCaixoteQuandoCaminhaoPara = v0 - a v0/A;

xCaminhaoFinal = v0^2/(2 A);
xCaixoteFinal = v0^2/(2 a);
deltaX = xCaixoteFinal - xCaminhaoFinal;

(* Resultado *)
Print["(a) v = ", NumberForm[N[vCaixoteQuandoCaminhaoPara], {3, 2}], " m/s"];
Print["(b) deltaX = ", NumberForm[N[deltaX], {3, 2}], " m"];

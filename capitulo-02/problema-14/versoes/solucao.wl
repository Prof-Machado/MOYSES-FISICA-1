(* Problema 2.14 - Profundidade do Poco *)

(* Dados *)
g = 9.8;
c = 330.0;
T = 2.0;

(* Queda + propagacao do som: g/(2c) tq^2 + tq - T = 0 *)
A = g/(2*c);
tq = (-1 + Sqrt[1 + 4*A*T])/(2*A);
h = g*tq^2/2;
tSom = h/c;

(* Resultado *)
Print["t queda = ", NumberForm[N[tq], {6, 3}], " s, t som = ", NumberForm[N[tSom], {6, 3}], " s"];
Print["h = ", NumberForm[N[h], {6, 1}], " m"];

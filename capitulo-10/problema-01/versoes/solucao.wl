(* Problema 10.1 - A Massa da Lua pela Apolo 8 *)

(* Dados *)
G = 6.67*10^-11;
r = 1.851*10^6;
T = 119*60;

(* Cálculo *)
M = 4*Pi^2*r^3/(G*T^2);

(* Resultado *)
Print["M = ", ScientificForm[N[M], 3], " kg"];

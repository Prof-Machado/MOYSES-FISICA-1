(* Problema 6.11 - O Poco de Potencial *)

(* Dados (exemplo numerico) *)
m = 1.0;
l = 2.0;
E = 5.0;
V0 = 3.0;

(* Calculo *)
v = Sqrt[2 (E - V0)/m];
tau = 2 l/v;

(* Resultado *)
Print["exemplo: v = ", N[v, 3], ", 2l/v = ", N[tau, 4], ", l*Sqrt[2m/(E-V0)] = ", N[l Sqrt[2 m/(E - V0)], 4]];

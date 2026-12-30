(* Problema 7.12 - Escape da Lua *)

(* Dados *)
G = 6.674*10^-11;
M = 7.35*10^22;
R = 1.738*10^6;

(* Cálculo *)
ve = Sqrt[2*G*M/R];

(* Resultado *)
Print["v_e = ", Round[N[ve]], " m/s"];

(* Problema 7.13 - O Satélite Síncrono *)

(* Dados *)
G = 6.674*10^-11;
M = 5.972*10^24;
R = 6.371*10^6;
T = 24*3600;

(* Cálculo *)
r  = (G*M*T^2/(4*Pi^2))^(1/3);
v  = Sqrt[2*G*M*(1/R - 1/r)];
vo = Sqrt[2*G*M*(1/R - 1/(2*r))];

(* Resultado *)
Print["(a) r = ", Round[N[r/10^3]], " km = ", NumberForm[N[r/R], {3, 2}], " R_T"];
Print["(b) v = ", NumberForm[N[v/10^3], {3, 2}], " km/s (com velocidade orbital: ",
      NumberForm[N[vo/10^3], {3, 2}], " km/s)"];

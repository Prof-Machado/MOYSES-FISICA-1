(* Problema 10.5 - A Densidade do Sol *)

(* Dados *)
G = 6.67*10^-11;
T = 365.25*86400;
alfa = (0.55/2) * Degree;

(* Cálculo *)
mu = 3*Pi/(G*T^2*alfa^3);

(* Resultado *)
Print["alfa = ", ScientificForm[N[alfa], 4], " rad; mu = ", N[mu, 4], " kg/m3"];

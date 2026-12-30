(* Problema 10.2 - Órbita Rasante e Densidade *)

(* Dados *)
G = 6.67*10^-11;
rho = 5520.0;
R = 6.37*10^6;

(* Cálculo *)
T = Sqrt[3*Pi/(G*rho)];
v = 2*Pi*R/T;

(* Resultado *)
Print["T = ", ScientificForm[N[T], 4], " s = ", N[T/60, 3], " min"];
Print["v = ", N[v/10^3, 3], " km/s"];

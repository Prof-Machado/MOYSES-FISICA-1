(* Problema 10.12 - O Túnel pelo Centro da Terra *)

(* Dados *)
g = 9.8; R = 6.37*10^6;

(* Cálculo *)
T = 2*Pi*Sqrt[R/g];
v = Sqrt[g*R];

(* Resultado *)
Print["T = ", ScientificForm[N[T], 4], " s = ", N[T/60, 3], " min"];
Print["v = ", N[v/10^3, 3], " km/s"];

(* Problema 13.11 - Principio de Mach: estimativa de Gamma *)

(* Dados *)
G = 6.674*10^-11; c = 2.998*10^8; MU = 10^52; ly = 9.461*10^15;
RU = 2*10^10 ly;

(* Calculo *)
gamInt = 3/2;
gamma = gamInt G MU/(c^2 RU);

(* Resultado *)
Print["integral: ", NumberForm[N[gamInt], {3, 4}], " (3/2); R_U = ", ScientificForm[N[RU], 3], " m; gamma = ", NumberForm[N[gamma], {3, 3}]];

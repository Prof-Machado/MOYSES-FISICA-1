(* Problema 1.2 - Folhas de uma arvore *)

(* Dados *)
r = 3.0;        (* m, raio da copa *)
camadas = 5;    (* numero de camadas de folhas *)
folha = 50*^-4; (* m^2, area de uma folha *)

(* Calculo *)
superficie = 4 * Pi * r^2;
n = camadas * superficie / folha;

(* Resultado *)
Print["Superficie da copa: ", N[superficie, 2], " m^2"];
Print["N = ", ScientificForm[N[n], 2], " folhas (ordem de grandeza 10^5)"];

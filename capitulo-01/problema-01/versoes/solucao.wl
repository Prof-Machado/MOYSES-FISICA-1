(* Problema 1.1 - Fios de cabelo *)

(* Dados *)
raio = 10;          (* cm, raio da cabeca *)
densidade = 200;    (* fios por cm^2 *)

(* Calculo *)
area = 0.5 * 4 * Pi * raio^2;   (* cm^2, metade de uma esfera *)
n = densidade * area;

(* Resultado *)
Print["Area do couro cabeludo: ", N[area, 3], " cm^2"];
Print["N = ", ScientificForm[N[n], 2], " fios (ordem de grandeza 10^5)"];

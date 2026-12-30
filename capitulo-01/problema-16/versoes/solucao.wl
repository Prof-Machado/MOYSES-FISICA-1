(* Problema 1.16 - O contador de areia de Arquimedes *)

(* Dados *)
raioUniverso = 1.5*^11;        (* m, raio do universo de Aristarco (Sol-estrelas) *)
diametrosGrao = {1, 0.1, 0.01}; (* mm *)
limite = 1*^51;                 (* maior numero no sistema de Arquimedes *)

(* Calculo *)
v = 4/3 * Pi * raioUniverso^3;
Do[
  n = v / (dMm * 1*^-3)^3;
  cabe = If[n < limite, "sim", "nao"];
  Print["d = ", dMm, " mm: N = ", ScientificForm[N[n], 2], "  (N < 10^51? ", cabe, ")"],
  {dMm, diametrosGrao}
]
Print["V = ", ScientificForm[N[v], 2], " m^3"];

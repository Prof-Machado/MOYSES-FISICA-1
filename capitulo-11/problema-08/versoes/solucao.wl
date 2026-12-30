(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.8 · A 3ª Lei De Kepler E Mercúrio *)

(* Dados *)
G = 6.67*10^-11; Ms = 1.99*10^30;
rp = 4.59*10^10; (* perélio *)
ra = 6.97*10^10; (* afélio *)

(* Cálculo *)
a = (rp + ra)/2;
T = 2 Pi Sqrt[a^3/(G Ms)];

(* Resultado *)
Print["a = ", ScientificForm[a, 3], " m; T = ", ScientificForm[T, 3],
  " s = ", N[T/86400, 3], " dias"];

Print["(a) l = 2mA/T    (b) T^2/a^3 = 4\[Pi]^2/(G Ms)"];
Print["(c) T = 2\[Pi]Sqrt[a^3/(G Ms)] = ", ScientificForm[T, 3],
  " s = ", Round[T/86400], " dias"];

(* Problema 6.3 - Particula no Trilho *)

(* Dados *)
coef = {1, 8, -9};

(* Calculo *)
raizes = x /. Solve[x^2 + 8 x - 9 == 0, x];
xv = -4;
vmax = Sqrt[9 - 8 xv - xv^2];

(* Resultado *)
Print["raizes de x^2 + 8x - 9: ", N[raizes, 4]];
Print["v maxima = ", N[vmax, 4], " m/s em x = ", xv, " m"];

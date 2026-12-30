(* Problema 1.11 - Diametro angular do Sol *)

(* Dados *)
minutosPorDia = 24 * 60;
tEclipse = 2;   (* min, duracao do eclipse *)

(* Calculo *)
alfa = 360 / minutosPorDia * tEclipse;   (* graus *)
alfaRad = alfa * Degree;

(* Resultado *)
Print["alfa = ", N[alfa, 3], " graus = ", ScientificForm[N[alfaRad], 2], " rad"];

(* Problema 3.30 -- Ida E Volta Com Vento *)

(* Dados *)
razoesVB = {0.2, 0.5, 0.8};
theta = Range[0, 2 Pi, 2 Pi/399];

(* Calculo e Resultado *)
Do[
  r = Sqrt[1 - b^2 Sin[theta]^2]/(1 - b^2);
  tParPerp = 1/Sqrt[1 - b^2];
  Print["v/V = ", b, ": t/t0 de ", NumberForm[Min[r], {4, 3}], " a ",
    NumberForm[Max[r], {4, 3}], "; t_par/t_perp = ",
    NumberForm[tParPerp, {4, 3}]],
  {b, razoesVB}
]

(* Problema 3.18 -- Os Ponteiros Do Relogio *)

(* Dados *)
nomes = {"segundos", "minutos", "horas"};
periodos = {60, 3600, 43200};

(* Calculo e Resultado *)
Do[
  w = 2 Pi/periodos[[k]];
  Print[nomes[[k]], ": T = ", periodos[[k]], " s, omega = ",
    ScientificForm[N[w], 3], " rad/s"],
  {k, Length[periodos]}
]

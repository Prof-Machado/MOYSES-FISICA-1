(* Problema 5.5 -- Subida e Descida com Resistencia do Ar *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)
(* Resistencia do ar proporcional a velocidade: a = -g - k v *)

(* Dados *)
g = 9.8; k = 0.5; v0 = 20.0;

(* Integracao da EDO com deteccao de eventos (apice e pouso) *)
tSubida = Indeterminate; hMax = Indeterminate; tFinal = Indeterminate;
NDSolve[{
    y'[t] == v[t], v'[t] == -g - k*v[t],
    y[0] == 0, v[0] == v0,
    WhenEvent[v[t] == 0, {tSubida = t, hMax = y[t]}],
    WhenEvent[y[t] == 0 && t > 0, {tFinal = t, "StopIntegration"}]
}, {y, v}, {t, 0, 10}];

tDescida = tFinal - tSubida;

(* Resultado *)
Print["subida ", NumberForm[tSubida, {4, 3}], " s, descida ", NumberForm[tDescida, {4, 3}],
      " s, altura max ", NumberForm[hMax, {4, 2}], " m"];

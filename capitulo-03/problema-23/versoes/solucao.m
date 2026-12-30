%% Problema 3.23 -- Quanto Tempo A Roda Girou

%% Dados: aceleracao (3 min), regime (w constante), freada (4 min)
theta_total = 1080;
w = 180;
t_acel = 3;
t_freada = 4;

%% Calculo
tc = (theta_total - 0.5*w*t_acel - 0.5*w*t_freada)/w;
t_total = t_acel + tc + t_freada;

%% Resultado
fprintf('tempo em regime = %.1f min\n', tc);
fprintf('tempo total     = %.1f min\n', t_total);

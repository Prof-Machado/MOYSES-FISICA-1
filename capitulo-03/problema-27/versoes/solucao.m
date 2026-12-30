%% Problema 3.27 -- Atravessando O Rio

%% Dados
v_barco = 2.5;
v_rio = 1.5;

%% (a) Remar perpendicular a margem
t_a = 1/v_barco;
deriva = v_rio*t_a;

%% (b) Remar direto ao ponto / remar e caminhar
t_direto = 1/sqrt(v_barco^2 - v_rio^2);
t_remar_andar = t_a + deriva/6;

%% Resultado
fprintf('(a) %.0f min, %.0f m rio abaixo\n', t_a*60, deriva*1000);
fprintf('(b) remar direto ao ponto: %.0f min\n', t_direto*60);
fprintf('(b) remar e caminhar:      %.0f min\n', t_remar_andar*60);

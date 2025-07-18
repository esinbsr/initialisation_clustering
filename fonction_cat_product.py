def classify_cat(x):

    if x in ['moveis_escritorio', 'moveis_decoracao', 'moveis_sala', 'moveis_cozinha_area_de_servico_jantar_e_jardim', 'cama_mesa_banho', 'casa_conforto', 'casa_conforto_2', 'casa_construcao', 'ferramentas_jardim', 'moveis_quarto', 'moveis_colchao_e_estofado']:
        return 'Furniture'
    
    elif x in ['automotivo', 'informatica_acessorios', 'instrumentos_musicais', 'consoles_games', 'relogios_presentes', 'climatizacao', 'telefonia', 'eletronicos', 'telefonia_fixa', 'tablets_impressao_imagem', 'pcs', 'portateis_casa_forno_e_cafe', 'eletroportateis', 'audio', 'sinalizacao_e_seguranca', 'seguros_e_servicos']:
        return 'Electronics'
    
    elif x in ['fashion_roupa_feminina', 'fashion_roupa_masculina', 'fashion_bolsas_e_acessorios', 'fashion_calcados', 'fashion_esporte', 'fashion_underwear_e_moda_praia', 'fashion_roupa_infanto_juvenil', 'bebes', 'cool_stuff']:
        return 'Fashion'
        
    elif x in ['utilidades_domesticas', 'casa_conforto', 'eletrodomesticos', 'eletrodomesticos_2', 'flores', 'construcao_ferramentas_jardim', 'ferramentas_jardim', 'construcao_ferramentas_iluminacao', 'construcao_ferramentas_ferramentas', 'malas_acessorios', 'la_cuisine', 'pet_shop', 'market_place']:
        return 'Home & Garden'
    
    elif x in ['esporte_lazer', 'brinquedos', 'cds_dvds_musicais', 'musica', 'dvds_blu_ray', 'cine_foto', 'artigos_de_festas', 'artigos_de_natal', 'artes_e_artesanato', 'artes']:
        return 'Entertainment'
    
    elif x in ['beleza_saude', 'perfumaria', 'fraldas_higiene']:
        return 'Beauty & Health'
    
    elif x in ['alimentos_bebidas', 'bebidas', 'alimentos']:
        return 'Food & Drinks'
    
    elif x in ['livros_interesse_geral', 'livros_tecnicos', 'livros_importados', 'papelaria']:
        return 'Books & Stationery'
    
    elif x in ['construcao_ferramentas_construcao', 'construcao_ferramentas_seguranca', 'industria_comercio_e_negocios', 'agro_industria_e_comercio']:
        return 'Industry & Construction'

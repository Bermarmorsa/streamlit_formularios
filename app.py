import streamlit as st


def main():
    st.title('Tutorial de Formularios en Streamlit')

    #menu lateral
    menu = ['Inicio', 'Formularios básicos', 'Enfoques formularios', 'Calculadora de salario', 'Reinicio formularios']
    choice = st.sidebar.selectbox('Selecciona', menu)


    if choice == 'Inicio':
        st.header('Bienvenido a los formularios de streamlit')
        st.write('''
        Esrte formulario enseña:
        - Creación basica de formularios
        - Diferentes enfoques para crear formularios
        - Formularios con columnas (Claculadora de salario)
        - Funcionalidad de reinicio de formularios 
        ''')
    elif choice== 'Formularios básicos':
        st.header('Bienvenido a los formularios de streamlit')
        st.write('Aprenderemos a hacer un formulario básico')

        #creamos el formulario
        with st.form(key='formulario_basico'):
            st.write('Formulario Simple de Registro')
            nombre = st.text_input('Nombre')
            apellido = st.text_input('Apellido')
            boton_enviar = st.form_submit_button('Enviar')
        if boton_enviar:
            st.success(f'{nombre}, Su formulario se ha enviado')


    elif choice == 'Enfoques formularios':
        st.header('Enfoques formularios')
        st.subheader('1. Enfoque con administrados de contexto')
        with st.form(key='formulario1'):
            st.write('Formulario 1 - Usando administrados de contexto')
            nombre = st.text_input('Nombre')
            enviar1 = st.form_submit_button('Iniciar sesión')
        if enviar1:
            st.success(f'Bienvenido {nombre}, iniciaste sesion')

        st.subheader('2. Enfoque declarado')
        formulario2 = st.form(key='formulario2')
        formulario2.write('Formulario 2 - Usando enfoque declarado')
        puesto = formulario2.selectbox('Puesto de trabajo', ['Cientifido de datos', 'Desarrollador', 'Doctor'])
        enviar2 =formulario2.form_submit_button('Añadir puesto')
        if enviar2:
            st.info(f'Añadiste el puesto: {puesto}')

    elif choice == 'Calculadora de salario':
        st.header('Calculadora de salario con columnas')

        with st.form(key='formululario_salario'):
            col1, col2, col3 = st.columns(3)   #genera 3 columnas y le asigna a cada una a una variales col1 ....

            with col1:
                tarifa_hora = st.number_input('Tarifa de horario (€)', min_value=0.0)
                st.write(f'Tarifa de horario: {tarifa_hora}')
            with col2:
                horas_semana = st.number_input('Horas de semana (h)', min_value=0.0, max_value=168.0)
                st.write(f'horas selecionadas: {horas_semana}')
            with col3:
                calcular = st.form_submit_button('Calcular salario')
                st.write(f"salario es {tarifa_hora * horas_semana} a la semana")

            if calcular:
                diario = tarifa_hora * (horas_semana / 5)
                semanal = tarifa_hora * horas_semana
                mensual = diario * 22
                anual = mensual * 12

                st.subheader('Desglose salario')
                nombre, montante = st.columns(2)

                with nombre:
                    st.write('Diario: ')
                    st.write('Semanal: ')
                    st.write('Mensual: ')
                    st.write('Anual: ')
                with montante:
                    st.write(f'€ {diario:.2f}')
                    st.write(f'€ {semanal:.2f}')
                    st.write(f'€ {mensual:.2f}')
                    st.write(f'€ {anual:.2f}')

    elif choice == 'Reinicio formularios':
        st.header('Reinicio formularios')
        st.write('Los formularios con clear_on_submit=True se reiniciarán después del envío')

        with st.form(key='formulario_reinicio', clear_on_submit=True):
            entrada_usuario = st.text_input('Entrada de usuario')
            apellido = st.text_input('Apellido')
            enviar = st.form_submit_button('Enviar')

        if enviar:
            st.success(f'{entrada_usuario} {apellido}, Inicia sesion')
            st.info('Formulario se limpio autmaticamente')

















if __name__ == '__main__':
    main()


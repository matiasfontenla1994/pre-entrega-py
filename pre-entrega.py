def ejecutar_sistema():
    # Lista que guarda la info que se va agregando
    productos = []

    while True:
        print("\n" + "="*40)
        print("   Gestion de inventario")
        print("="*40)
        print("1. Registrar nuevo producto")
        print("2. Mostrar inventario completo")
        print("3. Buscar producto por nombre")
        print("4. Buscar producto por categoria")
        print("5. Eliminar producto (ID)")
        
        opcion = input("\nSeleccione una opcion: ").strip()

        # --- 1. REGISTRAR PRODUCTO ---
        if opcion == "1":
            print("\n-- Subida de producto --")
            nombre = input("Nombre: ").strip().capitalize()
            categoria = input("Categoria: ").strip().capitalize()
            
            if not nombre or not categoria:
                print(" ⚠️ Error: Los campos no pueden estar vacios")
                continue

            precio = input("Precio (numero entero): ")
            if precio.isdigit():
                precio = int(precio)
                productos.append([nombre, categoria, precio])
                print(f" '{nombre}' registrado con exito")
            else:
                print(" ⚠️ Error: El precio debe ser un numero entero")

        # --- 2. VISUALIZAR PRODUCTOS ---
        elif opcion == "2":
            if not productos:
                print("\n El inventario esta vacio")
            else:
                print("\n" + "-"*65)
                print(f"{'ID':<4} {'Nombre':<20} {'Categoria':<20} {'Precio':<10}")
                print("-"*65)
                for i, p in enumerate(productos, 1):
                    # Limitamos visualmente el texto para que la tabla no se rompa
                    n_tabla = (p[0]) if len(p[0])  else p[0]
                    c_tabla = (p[1]) if len(p[1])  else p[1]
                    print(f"{i:<4} {n_tabla:<20} {c_tabla:<20} ${p[2]:<10}")

        # --- 3. BUSCAR PRODUCTOS (hace variacion entre mayuscula y minuscula para evitar errores basicos y hace busquedas relacionadas, ejemplo manzana puede haber roja y verde) ---
        elif opcion == "3":
            busqueda = input("\nNombre a buscar: ").strip().lower()
            encontrados = [p for p in productos if busqueda in p[0].lower()]

            if encontrados:
                 # ---  busca que coincida ---
                print(f"\n🔍 Coincidencias para '{busqueda}':")
                for p in encontrados:
                    print(f"• {p[0]} | Cat: {p[1]} | ${p[2]}")
            else:
                 # ---  Cuando no tiene resultados que coincidan ---
                print(f"\n ⚠️ No hay resultados para el nombre'{busqueda}'.")


         # --- 4. BUSCAR PRODUCTOS por categoria (simil productos) ---
        elif opcion == "4":
            busqueda = input("\n Categoria a buscar: ").strip().lower()
            encontrados = [p for p in productos if busqueda in p[1].lower()]

            if encontrados:
                 # ---  busca que coincida ---
                print(f"\n🔍 Coincidencias para '{busqueda}':")
                for p in encontrados:
                    print(f"• {p[0]} | Cat: {p[1]} | ${p[2]}")
            else:
                 # ---  Cuando no tiene resultados que coincidan ---
                print(f"\n ⚠️ No hay resultados para la categoria '{busqueda}'.")        

        # --- 5. ELIMINAR PRODUCTOS ---
        elif opcion == "5":
            # ---  Cuando productos esta vacio, dice que no hay productos ---
            if not productos:
                print("\n ⚠️ No hay productos para eliminar.")
                continue
            
            # Mostramos la lista primero para que el usuario vea qué ID elegir 
            print("\n--- Lista de productos para eliminar ---")
            for i, p in enumerate(productos, 1):
                print(f"{i}. {p[0]}")

            try:
                # --- luego de la lista le pide ingresar el elemento a eliminar ---
                id_eliminar = int(input("\nIngrese el ID del producto a borrar: "))
                
                # verifica si el ID existe en el rango de la lista
                if 1 <= id_eliminar <= len(productos):
                    eliminado = productos.pop(id_eliminar - 1)
                    print(f" Producto '{eliminado[0]}' eliminado correctamente.")
                else:
                    print(f" ⚠️ Error: El ID {id_eliminar} no existe en la lista.")
            
            except ValueError:
                print(" ⚠️ Error: Por favor, ingrese un numero de ID valido.")


        else:
            print("⚠️ Opcion invalida. Intente de nuevo.")

# Punto de inicio del programa
ejecutar_sistema()
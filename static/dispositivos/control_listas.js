console.log("C:/Users/Administrator/Desktop/evaluacion_1/dispositivos/static/dispositivos/control_listas.js")
const buscador_productos = document.querySelector("#buscador_productos")
const catalogo_productos = document.querySelector("#catalogo_de_productos")
const catalogo_alertas = document.querySelector("#listado_de_alertas_semanal")
const catalogo_mediciones = document.querySelector("#listado_de_mediciones")

function rellenar_tabla(datos){
  //console.log(datos)
  let tabla = ''
  catalogo_productos.innerHTML = ''
  
  datos.forEach(dato => {
  tabla = tabla + `<tr>
    <td>${dato.nombre}</td>
    <td>${dato.N_serie}</td>
    <td>${dato.zona}</td>
    </tr>`
    })
  catalogo_productos.innerHTML = tabla
}

function buscar_todos_los_producto(){
    /*const url = 'http://dispositivos/'*/
    //const url = "http://127.0.0.1:8000/api/dispositivos_sin_filtrar/"
    const url = "/api/dispositivos_sin_filtrar/"
    fetch(url)
    .then(respuesta => {
        if(!respuesta.ok){
          throw new Error (" :( ")
        }
        return respuesta.json()
    })
    .then(datos => {
      rellenar_tabla(datos)
      //rellenar_tabla(JSON.parse(datos))
    })
}

buscar_todos_los_producto()

buscador_productos.addEventListener('input', function(){
  const url = "/api/dispositivos/"
  fetch(`${url}?q=${this.value}`)
  .then(respuesta => {
    if (!respuesta.ok){
          //throw new Error ("falla en buscador_productos.addEventListener;  funcion encargada de buscar elementos filtrados")
        throw respuesta;
    }
    return respuesta.json()
  })
  .then(dato => {
    rellenar_tabla(dato)
  })
})


function rescatar_alertas(){
  const url = "/api/alertas/"
  fetch(url)

  .then(respuesta =>{
    if (!respuesta.ok){
      throw respuesta;
    }
    return respuesta.json()
  })

  .then(datos => {
  
    let tabla = ''
    catalogo_alertas.innerHTML = ''
  
    datos.forEach(dato => {
    tabla = tabla + `<tr>
      <td>${dato.producto}</td>
      <td>${dato.n_serie}</td>
      <td>${dato.mensaje}</td>
      <td>${dato.medida}</td>
      </tr>`
    })
  catalogo_alertas.innerHTML = tabla

  })
}

rescatar_alertas()

function rescatar_mediciones(){
const url = "/api/lista_mediciones"

fetch(url)

.then(respuesta => {
  if(!respuesta.ok){
    throw respuesta
  }
  return respuesta.json()
})

.then(datos => {
  let tabla = ''
    catalogo_mediciones.innerHTML = ''
  
    datos.forEach(dato => {
    tabla = tabla + `<tr>
      <td>${dato.producto}</td>
      <td>${dato.n_serie}</td>
      <td>${dato.medicion}</td>
      <td>${dato.fecha}</td>
      </tr>`
    })
  catalogo_mediciones.innerHTML = tabla
})
}

rescatar_mediciones()

/*

function buscar_productos(query){
    fetch(`/dispositivos/api/?q=${query}`)
    .then(response =>{
        if(!response.ok ){
            throw new Error('Network response was not ok');
        }
        return response.json(); // Convierte la respuesta a JSON
    })
    .then(data=>{
        tabla = ""
        catalogo.innerHTML = ""

        data.forEach(dato => {
            tabla = tabla + `<tr>
                                <td>${dato.nombre}</td>
                                <td>${dato.N_serie}</td>
                                <td>${dato.zona}</td>

                            </tr>`

        });
        catalogo.innerHTML = tabla

    })
}

buscador_productos.addEventListener("input", function(producto){
    console.log(this.value)
    buscar_productos(this.value)
})

function mostrar_alertas(){
  const url = '/dispositivos/api/alertas/';
fetch(url)
    .then(response => {
      if (!response.ok) {
        throw new Error('La respuesta de la red no fue correcta');
      }
      return response.json();
    })
    .then(data => {
      console.log('Datos recibidos:', data);

    })
    .catch(error => {
      console.error('Hubo un problema con la petición:', error);
    });}

    mostrar_alertas()
    */
document.addEventListener('DOMContentLoaded', ()=>{
  const forms = document.querySelectorAll('form[novalidate]');
  forms.forEach(f=>{
    f.addEventListener('submit', (e)=>{
      if(!f.checkValidity()){
        e.preventDefault();
        alert('Por favor completá los campos obligatorios.');
      }
    });
  });
});

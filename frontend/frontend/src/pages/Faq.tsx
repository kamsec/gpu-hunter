
const Faq = () => {

  const qAndA = [
    {
      q: 'Jak to działa?',
      a: 'Kilka razy dziennie automatycznie zbierane są ceny kart z polskich sklepów, nastepnie zapisywane do bazy danych i prezentowane na stronie w postaci tabel i wykresów.'
    },
    {
      q: 'Dlaczego brakuje cen starszych kart?',
      a: 'Moim założeniem było śledzenie cen kart dwóch najnowszych generacji NVidii i AMD. Jest to kompromis pomiędzy ilością pracy a przydatnością dla większości użytkowników.'
    },
    {
      q: 'Na stronie brakuje określonej karty graficznej, czy można ją dodać?',
      a: 'Staram się dodawać nowe karty w okolicach premiery. W przypadku gdyby jakiejś brakowało, proszę o kontakt.'
    },
    {
      q: 'Czy można dodać sklep lub innego producenta kart?',
      a: 'Tak, ważne jest jednak żeby sklep był w minimalnym stopniu popularny i miał zbliżoną ilość kart do sklepów już zamieszczonych.'
    },
    {
      q: 'Jak ta strona została zrobiona?',
      a: 'Narysowany został diagram, dostępny pod <a style="color: #7289da" href="/howitsmade">/howitsmade</a>'
    },
    {
      q: 'Jak skontaktować sie z twórcą strony?',
      a: 'Poprzez serwer <a style="color: #7289da" href="https://discord.gg/BeVEjX5grv">Discord</a>'
    },



  ]
  return (
    <div>
      <div className='col-span-8 2xl:col-span-6 mt-6 place-items-center'>
        <h1 className='mx-6 mt-6 h-14 font-extrabold text-4xl leading-tight text-center bg-clip-text text-transparent bg-gradient-to-b from-white to-gray-900'>
          FAQ</h1>
        <div className='text-lg text-center text-gray-600'>
          Najczęściej zadawane pytania
        </div>
        <div className='w-4/5 mx-auto h-[1px] mt-8 mb-6 bg-gradient-to-r from-transparent via-gray-500 to-transparent'></div>

        <div>
          <ul>
          {qAndA.map((qa) => {
            return(
              <li key={qa.q}>
                <div className='text-left text-sm mx-[5vw] md:mx-[20vw] md:text-base my-3'>
                  <h2 className='text-gray-600'>{qa.q}</h2>
                  <p className='text-gray-500' dangerouslySetInnerHTML={{__html: qa.a}}></p>
                </div>
              </li>
            )
          })}
          </ul>
        </div>
      </div>
    </div>
  )
}

export default Faq
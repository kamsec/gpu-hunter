
import bot_showcase from '../images/bot-showcase.png'

const color_code = 'text-yellow-700'
const color_arg = 'text-red-700'

const Notifications = () => {
  return (
    <div>
      <div className='col-span-8 2xl:col-span-6 mt-6 place-items-center'>
        <h1 className='mx-6 mt-6 h-14 font-extrabold text-4xl leading-tight text-center bg-clip-text text-transparent bg-gradient-to-b from-white to-gray-900'>
          Powiadomienia</h1>
        <div className='w-4/5 mx-auto h-[1px] mt-8 mb-6 bg-gradient-to-r from-transparent via-gray-500 to-transparent'></div>

        <div>
          <ul>
            <div className='text-left text-sm mx-[5vw] md:mx-[20vw] md:text-base my-3'>
              <div className='text-gray-600'>
                <p>
                  Aby umożliwić otrzymanie powiadomień o spadku cen, stworzony został bot,
                  ktory jest dostępny na serwerze <a className="text-[#7289da]" href="https://discord.gg/BeVEjX5grv">Discord</a>.
                  Po dołączeniu do serwera bot wysyła wiadomość powitalną wraz z instrukcją użytkowania.
                  Kontrolować bota można za pomoca kilku komend w wiadomościach prywatnych, dodając zasady śledzenia cen kart.
                  Po sprawdzeniu aktualnych cen, bot porównuje je z zasadami śledzenia, jeśli cena spadła do ustawionego poziomu lub poniżej niego, bot wyśle powiadomienie.
                </p>

                <br />

                <div className='mx-auto min-w-4/4 w-4/4 lg:w-2/4 py-2 px-1 rounded-2xl bg-[#313338] '>
                  <div className=' '>
                    <img src={bot_showcase}
                      alt='image'
                      className=' lazysizes'></img>
                  </div>
                </div>

                <br />

                <p>Dostępne komendy:</p>
                <div className="bg-gray-900 p-1 rounded-md">
                  <code className="  whitespace-pre-line">
                    <span className={color_code}>/help</span> - wyświetla pomoc<br />
                    <span className={color_code}>/list</span> - wyświetla obecnie śledzone karty<br />
                    <span className={color_code}>/rule</span> <span className={color_arg}>[karta] [producent] [sklep] [cena]</span> - dodaje kartę do śledzenia<br />
                    <span className={color_code}>/remove</span> <span className={color_arg}>[nr]</span> - usuwa kartę ze śledzenia<br />
                    <span className={color_code}>/remove-all</span> - usuwa wszystkie śledzone karty<br />
                  </code>
                </div>

                <br />

                <p>Przykłady:</p>
                <div className="bg-gray-900 p-1 rounded-md">
                  <code >
                    <span className={color_code}>/rule</span> <span className={color_arg}>rx7600</span>                      - gdy cena RX7600 spadnie o dowolną kwotę<br />
                    <span className={color_code}>/rule</span> <span className={color_arg}>rtx3080 2800</span>                - gdy cena RTX3080 spadnie do 2800zł lub niżej<br />
                    <span className={color_code}>/rule</span> <span className={color_arg}>rx7900xtx gigabyte 4000</span>     - gdy cena RX7900XTX marki GIGABYTE spadnie do 4000zł lub niżej<br />
                    <span className={color_code}>/rule</span> <span className={color_arg}>rtx4060ti asus morele 1700</span>  - gdy cena RTX4060Ti marki ASUS w sklepie morele spadnie do 1700zł lub niżej<br />
                    <span className={color_code}>/remove</span> <span className={color_arg}>2 3 5</span>                     - usuwa zasady śledzenia nr 2 3 i 5<br />
                  </code>
                </div>

                <br />

                <p>Karty:</p>
                <div className="bg-gray-900 p-1 rounded-md">
                  <code className="text-green-700">
                    rtx3050 rtx3060 rtx3060ti rtx3070 rtx3070ti rtx3080 rtx3080ti rtx3090 rtx3090ti rtx4060 rtx4060ti rtx4070 rtx4070ti rtx4080 rtx4090
                  </code>
                  <br />
                  <code className="text-red-700">
                    rx6400 rx6500xt rx6600 rx6600xt rx6650xt rx6700 rx6700xt rx6750xt rx6800 rx6800xt rx6900xt rx6950xt rx7600 rx7900xt rx7900xtx
                  </code>
                </div>

                <br />

                <p>Producenci:</p>
                <div className="bg-gray-900 p-1 rounded-md">
                  <code className="">
                    amd asrock asus afox biostar evga gainward gigabyte inno3d kfa2 manli msi palit pny powercolor sapphire xfx zotac
                  </code>
                </div>

                <br />

                <p>Sklepy:</p>
                <div className="bg-gray-900 p-1 rounded-md">
                  <code className="">
                    xkom morele komputronik mediaexpert rtveuroagd sferis proline avans
                  </code>
                </div>

                <br />

                <p>- Możesz ustawić maksymalnie 20 śledzonych kart.</p>
                <p>- Jeśli ustawiona zasada śledzenia spowoduje wysłanie powiadomienia, zostaje ona usunięta</p>

              </div>
            </div>
          </ul>
        </div>
      </div>
    </div>
  )
}

export default Notifications
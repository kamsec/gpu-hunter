
import diagram from '../images/diagram.png'

const color_code = 'text-yellow-700'
const color_arg = 'text-red-700'

const HowItsMade = () => {
  return (
    <div>
      <div className='col-span-8 2xl:col-span-6 my-12 place-items-center'>
        {/* <h1 className='mx-6 mt-6 h-14 font-extrabold text-4xl leading-tight text-center bg-clip-text text-transparent bg-gradient-to-b from-white to-gray-900'>
          Architektura</h1> */}
        {/* <div className='w-4/5 mx-auto h-[1px] mt-8 mb-6 bg-gradient-to-r from-transparent via-gray-500 to-transparent'></div> */}

        <div>
          <ul>
            <div className='text-left text-sm mx-[5vw] md:mx-[20vw] md:text-base my-3'>
              <div className='text-gray-500 text-center'>
                <p>
                  Dla ciekawych, narysowany został diagram przestawiający jak strona została zbudowana.
                </p>

                <br />
                <br />
                <br />

                <div className='mx-auto  py-2 px-1 rounded-2xl bg-[#ffffff] '>
                  <div className=' '>
                    <img src={diagram}
                      alt='image'
                      className=' lazysizes'></img>
                  </div>
                </div>

                <br />
                <br />
                <br />

                <p>
                  Diagram wygenerowany przy pomocy <a className='text-blue-500 'href='https://github.com/mingrammer/diagrams'>diagrams.py</a>
                </p>


              </div>
            </div>
          </ul>
        </div>
      </div>
    </div>
  )
}

export default HowItsMade
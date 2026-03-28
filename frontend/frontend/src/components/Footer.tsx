
import { Fade } from "react-awesome-reveal";

const Footer = () => {
    return (
        <div className='bottom-0 z-50 my-5'>
            {/* <Fade triggerOnce delay={300}> */}
                <div className='w-4/5 mx-auto h-[1px] mt-8 mb-4 bg-gradient-to-r from-transparent via-gray-500 to-transparent'></div>
                <div >
                    <span className='font-extrabold'>GPU-HUNTER</span><span> • 2023</span>
                </div>
            {/* </Fade> */}
        </div>
    )
}


export default Footer


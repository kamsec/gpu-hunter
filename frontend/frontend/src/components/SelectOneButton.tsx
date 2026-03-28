
import React from 'react'

const SelectOneButton = (
    { state, setState, targetState, targetText }:
        {
            // these 'any' are correct, narrowing them to number | text 1. doesnt work 2. is not valid - it could be any state
            state: any,
            setState: React.Dispatch<React.SetStateAction<any>>,
            targetState: any,
            targetText: JSX.Element
        }
) => {
    return (

        <button
            className={`rounded p-1 mx-1 w-20 max-h-8 bg-black border-gray-700 border-[1px] hover:bg-gray-900
            ${state == targetState ? ' bg-gray-900' : ' bg-black'}
            `}
            onClick={() => { setState(targetState) }}>
            <div className='flex my-auto align-middle items-center justify-center'>
                {targetText}
            </div>
        </button>
    )
}

export default SelectOneButton

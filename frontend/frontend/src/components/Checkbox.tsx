


import { readable, isKeyof } from './Commons'

const Checkbox = ({ label, checked, onChange }: {label: string, checked: boolean, onChange: React.ChangeEventHandler<HTMLInputElement>}) => {
    return (
      <div style={{colorScheme: 'dark'}} className="whitespace-nowrap">
        <label className="cursor-pointer">
          <input type="checkbox"
                 id={label}
                 name={label}
                 value={label}
                 className="
                  bg-primary
                  hover:bg-gray-300
                  cursor-pointer
                  w-4
                  h-4
                  accent-gray-500
                  border-2
                  border-amber-500
                  focus:outline-none
                  rounded-lg"
                 checked={checked}
                 style={{color: 'gray'}}
                 onChange={onChange}/>
          <span className='px-1'>{isKeyof(readable, label) ? readable[label] : 'error'}</span>
        </label>
      </div>
    );
  };
export default Checkbox;
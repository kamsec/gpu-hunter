import React from 'react'

import Checkbox from './Checkbox'

const handleClick = (
  e: React.ChangeEvent<HTMLInputElement>,
  setIsItemCheck: React.Dispatch<React.SetStateAction<string[]>>,
  isItemCheck: string[]) => {
  const { id, checked } = e.target;
  setIsItemCheck([...isItemCheck, id]);
  if (!checked) {
    setIsItemCheck(isItemCheck.filter(item => item !== id));
  }
};

export const handleSelectAll = (
  setItemsCheckAll: React.Dispatch<React.SetStateAction<boolean>>,
  isItemsCheckAll: boolean,
  setIsItemCheck: React.Dispatch<React.SetStateAction<string[]>>,
  items: string[]) => {
  setItemsCheckAll(!isItemsCheckAll);
  setIsItemCheck(items);
  if (isItemsCheckAll) {
    setIsItemCheck([]);
  }
};

export const itemsCatalog = (
  items: string[],
  setIsItemCheck: React.Dispatch<React.SetStateAction<string[]>>,
  isItemCheck: string[]) => {
  const catalog = items.map((item) => {
    return (
      <Checkbox
        key={item}
        label={item}
        onChange={(e) => handleClick(e, setIsItemCheck, isItemCheck)}
        checked={isItemCheck.includes(item)}
      />
    );
  });
  return catalog
}
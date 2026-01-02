import { Injectable } from '@nestjs/common';
import { Repository, DeleteResult } from 'typeorm';
import { InjectRepository } from '@nestjs/typeorm';
import { Inventory } from '../entities/inventory.entity';

@Injectable()
export class InventoryRepository {
  constructor(
    @InjectRepository(Inventory)
    private readonly inventoryRepository: Repository<Inventory>,
  ) {}

  async findAll(): Promise<Inventory[]> {
    return this.inventoryRepository.find();
  }

  async findById(id: number): Promise<Inventory | undefined> {
    return this.inventoryRepository.findOne(id);
  }

  async save(inventory: Inventory): Promise<Inventory> {
    return this.inventoryRepository.save(inventory);
  }

  async deleteById(id: number): Promise<DeleteResult> {
    return this.inventoryRepository.delete(id);
  }
}
```

```typescript
import { Entity, PrimaryGeneratedColumn, Column } from 'typeorm';

@Entity()
export class Inventory {
  @PrimaryGeneratedColumn()
  inventoryId: number;

  @Column()
  filmId: number;

  @Column()
  storeId: number;
}
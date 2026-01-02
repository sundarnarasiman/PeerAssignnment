import { Injectable } from '@nestjs/common';
import { Repository, EntityRepository } from 'typeorm';
import { Category } from '../entities/Category';

@EntityRepository(Category)
@Injectable()
export class CategoryRepository extends Repository<Category> {
  async findAll(): Promise<Category[]> {
    try {
      return await this.find();
    } catch (error) {
      throw new Error('Failed to fetch categories');
    }
  }

  async findById(id: number): Promise<Category | undefined> {
    try {
      return await this.findOne(id);
    } catch (error) {
      throw new Error(`Failed to find category with id ${id}`);
    }
  }

  async save(category: Category): Promise<Category> {
    try {
      return await this.save(category);
    } catch (error) {
      throw new Error('Failed to save category');
    }
  }

  async deleteById(id: number): Promise<void> {
    try {
      await this.delete(id);
    } catch (error) {
      throw new Error(`Failed to delete category with id ${id}`);
    }
  }
}
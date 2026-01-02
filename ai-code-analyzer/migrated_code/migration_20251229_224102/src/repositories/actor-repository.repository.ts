import { Injectable } from '@nestjs/common';
import { Repository, EntityRepository } from 'typeorm';
import { Actor } from '../entities/actor.entity';

@EntityRepository(Actor)
@Injectable()
export class ActorRepository extends Repository<Actor> {
  async findActorsByFirstNameAndLastName(firstName: string, lastName: string): Promise<Actor[]> {
    try {
      return await this.find({ where: { firstName, lastName } });
    } catch (error) {
      throw new Error(`Error finding actors by first name and last name: ${error.message}`);
    }
  }

  async findActorsByFirstName(firstName: string): Promise<Actor[]> {
    try {
      return await this.find({ where: { firstName } });
    } catch (error) {
      throw new Error(`Error finding actors by first name: ${error.message}`);
    }
  }

  async findActorsByLastName(lastName: string): Promise<Actor[]> {
    try {
      return await this.find({ where: { lastName } });
    } catch (error) {
      throw new Error(`Error finding actors by last name: ${error.message}`);
    }
  }

  async getActorByActorId(id: number): Promise<Actor> {
    try {
      const actor = await this.findOne(id);
      if (!actor) {
        throw new Error(`Actor with id ${id} not found`);
      }
      return actor;
    } catch (error) {
      throw new Error(`Error finding actor by id: ${error.message}`);
    }
  }
}